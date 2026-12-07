import csv
import maya.cmds as cmds
import maya.OpenMaya as om
import os

def export_to_csv():
    #selection = cmds.ls(selection=True)
    selection = ['QuickRigCharacter_Ctrl_HeadEffector','QuickRigCharacter_Ctrl_RightHand'] #'QuickRigCharacter_Ctrl_LeftHand',
    eyes = 'HumanBody:humanBody.vtx[178]' 
    cmds.select(selection, replace=True)
    body = cmds.ls(selection=True)
    if not body:
        print("NO SELECTION")
        return
    start = int(cmds.playbackOptions(ast=True, query=True))
    end = int(cmds.playbackOptions(aet=True, query=True))
    
    curr_time = cmds.currentTime(query=True)

    filepath = 'C:/Your/File/Path/Here' #insert own
    filename = cmds.file(query=True, sceneName=True)
    with open(filepath + filename[-4] + '.csv', 'w', newline= '') as csvfile:
        header = ['elapsed_time',  'frame', 
        'head_x', 'head_y', 'head_z', 'head_qx', 'head_qy', 'head_qz', 'head_qw',
     #   'left_x', 'left_y', 'left_z', 'left_qx', 'left_qy', 'left_qz', 'left_qw',
        'right_x', 'right_y', 'right_z', 'right_qx', 'right_qy', 'right_qz', 'right_qw'] #, 'eye_x','eye_y','eye_z']
        writer = csv.writer(csvfile)
        writer.writerow(header)
        fps = mel.eval('currentTimeUnitToFPS()')
        
        for frame in range(start, end + 1):
            cmds.currentTime(frame, edit=True)
            
            row = [cmds.currentTime( query=True)/fps, cmds.currentTime( query=True)]
            
            for obj in body:
                matrix_list = cmds.xform(obj, query=True, matrix=True, worldSpace=True)

                
                matrix = om.MMatrix()
                om.MScriptUtil.createMatrixFromList(matrix_list, matrix)
                xform_matrix = om.MTransformationMatrix(matrix)
                
                quat = xform_matrix.rotation()
                
                l = cmds.xform(obj, q=True, ws=True, t=True)
                tx = -1 * l[0] #cmds.getAttr(f"{obj}.translateX")
                ty = l[1] # cmds.getAttr(f"{obj}.translateY")
                tz = l[2] #cmds.getAttr(f"{obj}.translateZ")

                qx = quat.x
                qy = -1 * quat.y
                qz = -1 * quat.z
                qw = quat.w
                
                row.extend([tx,ty,tz,qx,qy,qz,qw])
            pos = cmds.pointPosition(eyes, world=True)
            row[2:5] = pos
            #row.extend(pos)
            
            writer.writerow(row)
        print("done")
        
        
    cmds.currentTime(curr_time, edit=True)

export_to_csv()